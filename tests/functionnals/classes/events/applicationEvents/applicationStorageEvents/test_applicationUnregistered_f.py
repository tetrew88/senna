"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationUnregistered
    target = ApplicationTarget()
