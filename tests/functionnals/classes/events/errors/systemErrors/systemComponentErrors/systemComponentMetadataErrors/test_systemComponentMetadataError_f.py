"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.systemComponentMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentMetadataError
    target = SystemComponentTarget()
