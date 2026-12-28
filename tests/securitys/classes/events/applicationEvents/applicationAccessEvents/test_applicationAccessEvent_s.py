"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationAccessEvents.applicationAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationAccessEvent
    target = ApplicationTarget()
