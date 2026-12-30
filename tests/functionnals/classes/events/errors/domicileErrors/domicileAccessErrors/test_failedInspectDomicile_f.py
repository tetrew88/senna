"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.failedInspectDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectDomicile
    target = DomicileTarget()