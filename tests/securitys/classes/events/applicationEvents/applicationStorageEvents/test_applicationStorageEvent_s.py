"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationStorageEvent
    target = ApplicationTarget()
