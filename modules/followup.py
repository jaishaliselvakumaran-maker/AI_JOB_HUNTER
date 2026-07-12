from datetime import datetime


class FollowUp:


    def pending(self, applications):

        today = datetime.now().date()

        reminders = []

        for app in applications:

            try:

                follow = datetime.strptime(

                    app[5],

                    "%Y-%m-%d"

                ).date()

                if follow <= today:

                    reminders.append(app)

            except:

                pass

        return reminders