"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.elementManagerMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerMetadataError
    target = ElementManagerTarget()