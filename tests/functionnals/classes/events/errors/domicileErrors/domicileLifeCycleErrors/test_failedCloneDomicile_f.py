"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedCloneDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneDomicile
    target = DomicileTarget()