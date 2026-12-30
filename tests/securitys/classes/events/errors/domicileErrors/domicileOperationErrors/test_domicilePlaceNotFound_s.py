"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicilePlaceNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicilePlaceNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicilePlaceNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicilePlaceNotFound
    target = DomicileTarget()