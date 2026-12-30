"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedDisableDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableDomicile
    target = DomicileTarget()