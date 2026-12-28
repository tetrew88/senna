"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationRegistered
    target = ApplicationTarget()
