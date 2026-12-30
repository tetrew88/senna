"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedActivateDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateDomicile
    target = DomicileTarget()