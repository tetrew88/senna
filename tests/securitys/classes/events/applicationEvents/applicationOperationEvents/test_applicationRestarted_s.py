"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationRestarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationRestarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationRestarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationRestarted
    target = ApplicationTarget()
