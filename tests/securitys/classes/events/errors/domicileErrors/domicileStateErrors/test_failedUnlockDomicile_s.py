"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedUnlockDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockDomicile
    target = DomicileTarget()