"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationSaved
    target = ApplicationTarget()
