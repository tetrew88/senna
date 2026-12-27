"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedInspectSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectSystemComponent
    target = SystemComponentTarget()
