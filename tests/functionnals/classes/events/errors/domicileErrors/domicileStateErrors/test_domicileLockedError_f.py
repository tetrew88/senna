"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileLockedError
    target = DomicileTarget()