"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationPriorityChanged
    target = ApplicationTarget()
