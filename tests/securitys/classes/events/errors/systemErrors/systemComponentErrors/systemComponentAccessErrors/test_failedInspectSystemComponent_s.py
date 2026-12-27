"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedInspectSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectSystemComponent
    target = SystemComponentTarget()
