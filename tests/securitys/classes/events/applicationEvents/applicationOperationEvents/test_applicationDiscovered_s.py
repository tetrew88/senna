"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationDiscovered import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationDiscovered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationDiscovered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationDiscovered
    target = ApplicationTarget()
