"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationStorageEvent
    target = ApplicationTarget()
