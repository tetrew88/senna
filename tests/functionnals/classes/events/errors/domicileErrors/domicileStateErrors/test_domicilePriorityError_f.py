"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicilePriorityError
    target = DomicileTarget()