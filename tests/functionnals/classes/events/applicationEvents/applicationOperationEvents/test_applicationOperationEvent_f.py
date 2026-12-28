"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationOperationEvent
    target = ApplicationTarget()
