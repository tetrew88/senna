"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserSourceNameUpdated
    target = UserTarget()
    mothers = (UserMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "userMetadataEvent",
        "event": "user source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user source name updated event",
        "classDescription": "class contained all basic information/functinality of a user source name updated event"
    }
