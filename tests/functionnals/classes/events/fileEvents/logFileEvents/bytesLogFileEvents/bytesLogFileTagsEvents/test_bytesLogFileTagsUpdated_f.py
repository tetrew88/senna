"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileTagsUpdated
    target = BytesLogFileTarget()
