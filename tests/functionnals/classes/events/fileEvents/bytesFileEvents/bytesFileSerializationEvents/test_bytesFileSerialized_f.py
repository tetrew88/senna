"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileSerializationEvents.bytesFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileSerialized
    target = BytesFileTarget()
