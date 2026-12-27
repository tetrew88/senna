"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileTagsUpdated
    target = BytesLogFileTarget()
