"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedInitializeDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeDomicile
    target = DomicileTarget()