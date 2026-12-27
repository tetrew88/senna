"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileTagsUpdated
    target = BytesFileTarget()
