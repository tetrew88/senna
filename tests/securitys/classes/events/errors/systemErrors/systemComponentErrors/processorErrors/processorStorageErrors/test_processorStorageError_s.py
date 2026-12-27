"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.processorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorStorageError
    target = ProcessorTarget()
