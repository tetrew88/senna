"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStorageEvents.applicationRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationRegistered
    target = ApplicationTarget()
