"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.domicileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMetadataError
    target = DomicileTarget()