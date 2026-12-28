"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationLoaded
    target = ApplicationTarget()
