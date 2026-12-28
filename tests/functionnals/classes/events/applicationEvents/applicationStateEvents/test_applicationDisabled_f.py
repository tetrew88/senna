"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationDisabled
    target = ApplicationTarget()
