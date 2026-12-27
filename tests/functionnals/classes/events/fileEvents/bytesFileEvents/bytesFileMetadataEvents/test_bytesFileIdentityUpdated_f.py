"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileIdentityUpdated
    target = BytesFileTarget()
