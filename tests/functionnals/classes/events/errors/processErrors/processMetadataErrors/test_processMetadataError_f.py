"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.processMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMetadataError
    target = ProcessTarget()
