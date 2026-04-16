#!/usr/bin/env python3
"""
AI Learning Progress Tracker
Helps track your progress through the AI learning course
"""

import json
import os
from datetime import datetime

class ProgressTracker:
    def __init__(self, progress_file="progress_tracker.json"):
        self.progress_file = progress_file
        self.load_progress()

    def load_progress(self):
        """Load progress from JSON file"""
        if os.path.exists(self.progress_file):
            with open(self.progress_file, 'r') as f:
                self.progress = json.load(f)
        else:
            self.progress = self.create_default_progress()

    def create_default_progress(self):
        """Create default progress structure"""
        return {
            "course": "AI Learning Course for Experienced Developers",
            "start_date": datetime.now().strftime("%Y-%m-%d"),
            "last_updated": datetime.now().strftime("%Y-%m-%d"),
            "total_weeks": 8,
            "current_week": 1,
            "overall_progress": 0,
            "weeks": {
                str(i): {
                    "title": f"Week {i}",
                    "status": "not_started",
                    "topics_completed": [],
                    "assignments_completed": [],
                    "notes": "",
                    "completion_percentage": 0
                } for i in range(1, 9)
            },
            "skills_learned": [],
            "projects_completed": [],
            "challenges_faced": [],
            "resources_used": [],
            "goals": []
        }

    def save_progress(self):
        """Save progress to JSON file"""
        self.progress["last_updated"] = datetime.now().strftime("%Y-%m-%d")
        with open(self.progress_file, 'w') as f:
            json.dump(self.progress, f, indent=2)

    def update_week_status(self, week, status):
        """Update week status"""
        if str(week) in self.progress["weeks"]:
            self.progress["weeks"][str(week)]["status"] = status
            if status == "completed":
                self.progress["weeks"][str(week)]["completion_percentage"] = 100
            self.update_overall_progress()

    def add_topic_completed(self, week, topic):
        """Add completed topic to week"""
        if str(week) in self.progress["weeks"]:
            if topic not in self.progress["weeks"][str(week)]["topics_completed"]:
                self.progress["weeks"][str(week)]["topics_completed"].append(topic)
                self.update_week_completion(week)

    def add_assignment_completed(self, week, assignment):
        """Add completed assignment to week"""
        if str(week) in self.progress["weeks"]:
            if assignment not in self.progress["weeks"][str(week)]["assignments_completed"]:
                self.progress["weeks"][str(week)]["assignments_completed"].append(assignment)
                self.update_week_completion(week)

    def update_week_completion(self, week):
        """Update week completion percentage"""
        week_data = self.progress["weeks"][str(week)]
        topics_count = len(week_data["topics_completed"])
        assignments_count = len(week_data["assignments_completed"])

        # Assume 50% topics, 50% assignments for completion
        completion = (topics_count + assignments_count) / 10 * 100  # Adjust denominator as needed
        week_data["completion_percentage"] = min(100, completion)
        self.update_overall_progress()

    def update_overall_progress(self):
        """Update overall course progress"""
        total_completion = sum(week["completion_percentage"] for week in self.progress["weeks"].values())
        self.progress["overall_progress"] = total_completion / self.progress["total_weeks"]

    def add_skill_learned(self, skill):
        """Add learned skill"""
        if skill not in self.progress["skills_learned"]:
            self.progress["skills_learned"].append(skill)

    def add_project_completed(self, project):
        """Add completed project"""
        if project not in self.progress["projects_completed"]:
            self.progress["projects_completed"].append(project)

    def add_challenge(self, challenge):
        """Add challenge faced"""
        self.progress["challenges_faced"].append({
            "challenge": challenge,
            "date": datetime.now().strftime("%Y-%m-%d")
        })

    def get_progress_report(self):
        """Generate progress report"""
        report = f"""
AI Learning Progress Report
===========================
Course: {self.progress['course']}
Start Date: {self.progress['start_date']}
Last Updated: {self.progress['last_updated']}
Overall Progress: {self.progress['overall_progress']:.1f}%

Weekly Progress:
"""
        for week_num in range(1, 9):
            week = self.progress["weeks"][str(week_num)]
            report += f"Week {week_num}: {week['title']} - {week['status']} ({week['completion_percentage']:.1f}%)\n"

        report += f"\nSkills Learned: {', '.join(self.progress['skills_learned'])}\n"
        report += f"Projects Completed: {', '.join(self.progress['projects_completed'])}\n"

        if self.progress["challenges_faced"]:
            report += "\nRecent Challenges:\n"
            for challenge in self.progress["challenges_faced"][-3:]:  # Last 3 challenges
                report += f"- {challenge['challenge']} ({challenge['date']})\n"

        return report

def main():
    tracker = ProgressTracker()

    print("AI Learning Progress Tracker")
    print("============================")
    print(tracker.get_progress_report())

    # Interactive mode
    while True:
        print("\nOptions:")
        print("1. Mark topic as completed")
        print("2. Mark assignment as completed")
        print("3. Update week status")
        print("4. Add learned skill")
        print("5. Add completed project")
        print("6. Add challenge faced")
        print("7. View full report")
        print("8. Save and exit")

        choice = input("\nEnter choice (1-8): ").strip()

        if choice == "1":
            week = input("Week number: ")
            topic = input("Topic completed: ")
            tracker.add_topic_completed(int(week), topic)
            print("Topic added!")

        elif choice == "2":
            week = input("Week number: ")
            assignment = input("Assignment completed: ")
            tracker.add_assignment_completed(int(week), assignment)
            print("Assignment added!")

        elif choice == "3":
            week = input("Week number: ")
            status = input("Status (not_started, in_progress, completed): ")
            tracker.update_week_status(int(week), status)
            print("Status updated!")

        elif choice == "4":
            skill = input("Skill learned: ")
            tracker.add_skill_learned(skill)
            print("Skill added!")

        elif choice == "5":
            project = input("Project completed: ")
            tracker.add_project_completed(project)
            print("Project added!")

        elif choice == "6":
            challenge = input("Challenge faced: ")
            tracker.add_challenge(challenge)
            print("Challenge added!")

        elif choice == "7":
            print(tracker.get_progress_report())

        elif choice == "8":
            tracker.save_progress()
            print("Progress saved!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()