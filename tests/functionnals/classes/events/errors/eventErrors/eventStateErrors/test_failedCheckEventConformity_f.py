"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedCheckEventConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEventConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEventConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEventConformity
    target = EventTarget()
