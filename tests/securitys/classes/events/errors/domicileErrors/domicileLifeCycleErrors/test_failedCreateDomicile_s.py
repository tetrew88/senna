"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedCreateDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateDomicile
    target = DomicileTarget()