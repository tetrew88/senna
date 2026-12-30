"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.domicileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileLifeCycleError
    target = DomicileTarget()