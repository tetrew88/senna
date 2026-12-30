"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.domicileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileExpiredError
    target = DomicileTarget()