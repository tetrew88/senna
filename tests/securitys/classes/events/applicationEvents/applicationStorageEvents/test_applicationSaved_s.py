"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationSaved
    target = ApplicationTarget()
