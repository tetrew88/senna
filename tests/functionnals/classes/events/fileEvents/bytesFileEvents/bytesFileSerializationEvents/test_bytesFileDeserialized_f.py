"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileSerializationEvents.bytesFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileDeserialized
    target = BytesFileTarget()
