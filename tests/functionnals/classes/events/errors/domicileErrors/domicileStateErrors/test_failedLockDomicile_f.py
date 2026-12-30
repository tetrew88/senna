"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedLockDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockDomicile
    target = DomicileTarget()