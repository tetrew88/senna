"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedUpdateDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicile
    target = DomicileTarget()