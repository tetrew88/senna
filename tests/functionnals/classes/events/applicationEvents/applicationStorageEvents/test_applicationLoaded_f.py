"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationLoaded
    target = ApplicationTarget()
