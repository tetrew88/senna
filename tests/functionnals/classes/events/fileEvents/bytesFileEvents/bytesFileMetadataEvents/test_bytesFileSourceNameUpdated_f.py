"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileSourceNameUpdated
    target = BytesFileTarget()
