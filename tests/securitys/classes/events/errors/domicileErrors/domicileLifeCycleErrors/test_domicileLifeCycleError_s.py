"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.domicileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileLifeCycleError
    target = DomicileTarget()