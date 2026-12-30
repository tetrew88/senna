"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileLockedError
    target = DomicileTarget()