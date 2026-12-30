"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.domicileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileExpiredError
    target = DomicileTarget()