"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedCreateDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateDomicile
    target = DomicileTarget()