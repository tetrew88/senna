"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.systemComponentMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentMetadataError
    target = SystemComponentTarget()
