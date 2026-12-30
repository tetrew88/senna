"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedLockDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockDomicile
    target = DomicileTarget()