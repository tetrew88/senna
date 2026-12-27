"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileSourceNameUpdated
    target = FileTarget()
