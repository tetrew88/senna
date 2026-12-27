"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedCheckEventConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEventConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEventConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEventConformity
    target = EventTarget()
