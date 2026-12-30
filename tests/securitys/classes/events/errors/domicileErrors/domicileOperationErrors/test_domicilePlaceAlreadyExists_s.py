"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicilePlaceAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicilePlaceAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicilePlaceAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicilePlaceAlreadyExists
    target = DomicileTarget()