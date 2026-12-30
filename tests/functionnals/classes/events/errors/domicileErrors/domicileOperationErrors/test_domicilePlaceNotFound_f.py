"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicilePlaceNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicilePlaceNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicilePlaceNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicilePlaceNotFound
    target = DomicileTarget()