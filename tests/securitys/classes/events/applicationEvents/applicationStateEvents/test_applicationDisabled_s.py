"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationDisabled
    target = ApplicationTarget()
