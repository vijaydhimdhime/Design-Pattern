# # # -------------------------------
# # # Subject
# # # -------------------------------
# #
# # class LoanApplication:
# #
# #     def __init__(self):
# #         self.observers = []
# #         self.status = None
# #
# #     def subscribe(self, observer):
# #         self.observers.append(observer)
# #
# #     def unsubscribe(self, observer):
# #         self.observers.remove(observer)
# #
# #     def notify(self):
# #         for observer in self.observers:
# #             observer.update(self.status)
# #
# #     def set_status(self, status):
# #         print(f"\nLoan Status Updated → {status}")
# #         self.status = status
# #         self.notify()
# #
# #
# # # -------------------------------
# # # Observers
# # # -------------------------------
# #
# # class SMSService:
# #
# #     def update(self, status):
# #         print(f"SMS sent to customer: Loan status is {status}")
# #
# #
# # class EmailService:
# #
# #     def update(self, status):
# #         print(f"Email sent: Loan status changed to {status}")
# #
# #
# # class DashboardService:
# #
# #     def update(self, status):
# #         print(f"Dashboard updated with new status: {status}")
# #
# #
# # # -------------------------------
# # # Demo
# # # -------------------------------
# #
# # loan = LoanApplication()
# #
# # sms = SMSService()
# # email = EmailService()
# # dashboard = DashboardService()
# #
# # # observers subscribe
# # loan.subscribe(sms)
# # loan.subscribe(email)
# # loan.subscribe(dashboard)
# #
# # # status change events
# # loan.set_status("Application Submitted")
# # loan.set_status("Loan Approved")
# # loan.set_status("Loan Disbursed")
#
#
#
# # -------------------------------
# # Subject (YouTube Channel)
# # -------------------------------
#
# class YouTubeChannel:
#
#     def __init__(self, name):
#         self.name = name
#         self.subscribers = []
#
#     def subscribe(self, subscriber):
#         self.subscribers.append(subscriber)
#
#     def unsubscribe(self, subscriber):
#         self.subscribers.remove(subscriber)
#
#     def notify(self, video_title):
#         for sub in self.subscribers:
#             sub.update(self.name, video_title)
#
#     def upload_video(self, video_title):
#         print(f"\nNew video uploaded on {self.name}: {video_title}")
#         self.notify(video_title)
#
#
# # -------------------------------
# # Observer (Subscriber)
# # -------------------------------
#
# class Subscriber:
#
#     def __init__(self, name):
#         self.name = name
#
#     def update(self, channel_name, video_title):
#         print(f"{self.name} received notification from {channel_name}: {video_title}")
#
#
# # -------------------------------
# # Demo
# # -------------------------------
#
# channel = YouTubeChannel("Tech Learning")
#
# user1 = Subscriber("Rahul")
# user2 = Subscriber("Amit")
# user3 = Subscriber("Sneha")
#
# # subscribe users
# channel.subscribe(user1)
# channel.subscribe(user2)
# channel.subscribe(user3)
#
# # upload video
# channel.upload_video("Observer Pattern Explained")
# channel.upload_video("Python Design Patterns")

import logging

# ---------------------------------
# Logger Configuration
# ---------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# -------------------------------
# Subject (YouTube Channel)
# -------------------------------

class YouTubeChannel:

    def __init__(self, name):
        logger.info("YouTubeChannel __init__ started")

        self.name = name
        self.subscribers = []

        logger.info("YouTubeChannel __init__ completed")


    def subscribe(self, subscriber):
        logger.info("subscribe() started")

        self.subscribers.append(subscriber)

        logger.info(f"{subscriber.name} subscribed to {self.name}")

        logger.info("subscribe() completed")


    def unsubscribe(self, subscriber):
        logger.info("unsubscribe() started")

        self.subscribers.remove(subscriber)

        logger.info(f"{subscriber.name} unsubscribed from {self.name}")

        logger.info("unsubscribe() completed")


    def notify(self, video_title):
        logger.info("notify() started")

        for sub in self.subscribers:

            # DEBUG POINT (Breakpoint here)
            logger.info(f"Sending notification to {sub.name}")

            sub.update(self.name, video_title)

        logger.info("notify() completed")


    def upload_video(self, video_title):
        logger.info("upload_video() started")

        print(f"\nNew video uploaded on {self.name}: {video_title}")

        # DEBUG POINT (Breakpoint here)
        logger.info("Calling notify() to inform subscribers")

        self.notify(video_title)

        logger.info("upload_video() completed")


# -------------------------------
# Observer (Subscriber)
# -------------------------------

class Subscriber:

    def __init__(self, name):
        logger.info("Subscriber __init__ started")

        self.name = name

        logger.info(f"Subscriber created: {self.name}")

        logger.info("Subscriber __init__ completed")


    def update(self, channel_name, video_title):
        logger.info("update() started")

        print(f"{self.name} received notification from {channel_name}: {video_title}")

        logger.info(f"{self.name} notified for video: {video_title}")

        logger.info("update() completed")


# -------------------------------
# Demo
# -------------------------------

logger.info("Program started")

channel = YouTubeChannel("Tech Learning")

user1 = Subscriber("Rahul")
user2 = Subscriber("Amit")
user3 = Subscriber("Sneha")

# subscribe users
channel.subscribe(user1)
channel.subscribe(user2)
channel.subscribe(user3)

# upload video
channel.upload_video("Observer Pattern Explained")
channel.upload_video("Python Design Patterns")

logger.info("Program completed")