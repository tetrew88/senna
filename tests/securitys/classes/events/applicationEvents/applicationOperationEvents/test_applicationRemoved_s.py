"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationRemoved
    target = ApplicationTarget()
