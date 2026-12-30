"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicilePlaceAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicilePlaceAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicilePlaceAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicilePlaceAlreadyExists
    target = DomicileTarget()