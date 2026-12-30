"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedUnlockDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockDomicile
    target = DomicileTarget()