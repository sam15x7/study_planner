from datetime import datetime, timedelta
from typing import List, Dict, Optional
from sqlalchemy.orm import Session
from .. import models, schemas
from ..crud import get_subjects, get_topics, get_exams, get_availability, get_study_sessions


class StudyScheduler:
    """
    Core service for generating smart study schedules based on:
    - Subjects and topics
    - Exam dates and priorities
    - User availability
    - Topic difficulty levels
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    def generate_schedule(self, user_id: int, days_ahead: int = 30) -> List[schemas.StudySessionCreate]:
        """
        Generate a smart study schedule for the next `days_ahead` days.
        
        Args:
            user_id: ID of the user requesting the schedule
            days_ahead: Number of days ahead to generate schedule for
            
        Returns:
            List of StudySessionCreate objects representing the planned sessions
        """
        # Get user's data
        subjects = get_subjects(self.db, user_id)
        exams = get_exams(self.db, user_id)
        availability = get_availability(self.db, user_id)
        sessions = []
        
        # Process availability into a structured format
        availability_by_day = self._process_availability(availability)
        
        # Get exam priorities and deadlines
        exam_schedule = self._process_exams(exams)
        
        # Get all topics across all subjects
        all_topics = []
        for subject in subjects:
            topics = get_topics(self.db, subject.id)
            for topic in topics:
                all_topics.append({
                    'id': topic.id,
                    'subject_id': topic.subject_id,
                    'name': topic.name,
                    'estimated_hours': topic.estimated_hours or 1.0,
                    'difficulty_level': topic.difficulty_level or 1,
                    'subject_name': subject.name
                })
        
        # Generate the schedule
        start_date = datetime.now().date()
        end_date = start_date + timedelta(days=days_ahead)
        
        current_date = start_date
        while current_date <= end_date:
            day_availability = availability_by_day.get(current_date.weekday(), [])
            
            # Skip days with no availability
            if not day_availability:
                current_date += timedelta(days=1)
                continue
            
            # Determine which subjects/exams to prioritize for this day
            prioritized_topics = self._get_prioritized_topics(
                all_topics, exam_schedule, current_date
            )
            
            # Allocate time based on availability and priorities
            daily_sessions = self._allocate_daily_sessions(
                prioritized_topics, day_availability, current_date
            )
            
            sessions.extend(daily_sessions)
            current_date += timedelta(days=1)
        
        return sessions
    
    def _process_availability(self, availability_list: List[models.Availability]) -> Dict[int, List[Dict]]:
        """
        Process availability into a dictionary keyed by weekday (0=Monday, 6=Sunday)
        """
        availability_by_day = {}
        for availability in availability_list:
            day_of_week = availability.day_of_week  # Assuming this is 0-6 for Monday-Sunday
            if day_of_week not in availability_by_day:
                availability_by_day[day_of_week] = []
            
            availability_by_day[day_of_week].append({
                'start_time': availability.start_time,
                'end_time': availability.end_time,
                'max_daily_hours': availability.max_daily_hours
            })
        
        return availability_by_day
    
    def _process_exams(self, exams: List[models.Exam]) -> Dict[int, Dict]:
        """
        Process exams into a structured format with priority information
        """
        exam_schedule = {}
        for exam in exams:
            exam_schedule[exam.subject_id] = {
                'exam_date': exam.date,
                'priority': exam.priority or 1,
                'name': exam.name
            }
        
        return exam_schedule
    
    def _get_prioritized_topics(self, topics: List[Dict], exam_schedule: Dict, current_date: datetime.date) -> List[Dict]:
        """
        Determine which topics to prioritize based on exam proximity, difficulty, and other factors
        """
        prioritized = []
        
        for topic in topics:
            subject_id = topic['subject_id']
            priority_score = 0
            
            # Check if this subject has an upcoming exam
            if subject_id in exam_schedule:
                exam_date = exam_schedule[subject_id]['exam_date']
                days_until_exam = (exam_date - current_date).days
                
                # Higher priority for closer exams
                if days_until_exam <= 7:
                    priority_score += 10
                elif days_until_exam <= 14:
                    priority_score += 7
                elif days_until_exam <= 30:
                    priority_score += 4
                
                # Factor in exam priority weight
                priority_score += exam_schedule[subject_id]['priority'] * 2
                
                # Factor in topic difficulty (more difficult topics get higher priority earlier)
                priority_score += topic['difficulty_level'] * 1.5
            
            # Add other factors as needed
            topic_with_priority = topic.copy()
            topic_with_priority['priority_score'] = priority_score
            prioritized.append(topic_with_priority)
        
        # Sort by priority score (highest first)
        prioritized.sort(key=lambda x: x['priority_score'], reverse=True)
        return prioritized
    
    def _allocate_daily_sessions(self, prioritized_topics: List[Dict], day_availability: List[Dict], 
                                current_date: datetime.date) -> List[schemas.StudySessionCreate]:
        """
        Allocate study sessions for a single day based on available time and topic priorities
        """
        sessions = []
        
        if not day_availability:
            return sessions
        
        # Calculate total available time for the day
        max_daily_hours = day_availability[0].get('max_daily_hours', 8.0)  # Default to 8 hours if not specified
        allocated_hours = 0.0
        
        # Allocate time to topics based on priority
        for topic in prioritized_topics:
            if allocated_hours >= max_daily_hours:
                break
            
            remaining_hours = max_daily_hours - allocated_hours
            hours_to_allocate = min(topic['estimated_hours'], remaining_hours, 2.0)  # Max 2 hours per session
            
            if hours_to_allocate > 0:
                session = schemas.StudySessionCreate(
                    subject_id=topic['subject_id'],
                    topic_id=topic['id'],
                    scheduled_date=current_date,
                    duration_hours=hours_to_allocate,
                    title=f"Study {topic['subject_name']}: {topic['name']}",
                    status="scheduled"
                )
                
                sessions.append(session)
                allocated_hours += hours_to_allocate
        
        return sessions


def generate_study_schedule(db: Session, user_id: int, days_ahead: int = 30) -> List[schemas.StudySessionCreate]:
    """
    Main function to generate a study schedule for a user
    """
    scheduler = StudyScheduler(db)
    return scheduler.generate_schedule(user_id, days_ahead)