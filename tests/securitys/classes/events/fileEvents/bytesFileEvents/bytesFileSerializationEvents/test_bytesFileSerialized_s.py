"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileSerializationEvents.bytesFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileSerialized
    target = BytesFileTarget()
