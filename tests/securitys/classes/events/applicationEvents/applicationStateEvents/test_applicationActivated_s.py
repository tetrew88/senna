"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationActivated
    target = ApplicationTarget()
