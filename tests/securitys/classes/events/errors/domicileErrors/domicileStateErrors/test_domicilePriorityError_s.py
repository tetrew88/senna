"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicilePriorityError
    target = DomicileTarget()