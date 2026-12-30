"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.domicileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileStorageError
    target = DomicileTarget()