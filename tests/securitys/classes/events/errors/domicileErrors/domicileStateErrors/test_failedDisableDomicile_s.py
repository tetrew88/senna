"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedDisableDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableDomicile
    target = DomicileTarget()