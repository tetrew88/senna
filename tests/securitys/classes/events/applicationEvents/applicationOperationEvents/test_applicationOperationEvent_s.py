"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationOperationEvent
    target = ApplicationTarget()
