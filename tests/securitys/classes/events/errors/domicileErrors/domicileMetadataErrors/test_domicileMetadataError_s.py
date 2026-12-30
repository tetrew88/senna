"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.domicileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMetadataError
    target = DomicileTarget()