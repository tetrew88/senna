"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.processorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorStorageError
    target = ProcessorTarget()
